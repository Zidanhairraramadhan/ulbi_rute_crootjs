package id.ac.ulbi.maps

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.google.android.material.button.MaterialButton
import com.google.android.material.switchmaterial.SwitchMaterial
import org.maplibre.android.MapLibre
import org.maplibre.android.camera.CameraPosition
import org.maplibre.android.camera.CameraUpdateFactory
import org.maplibre.android.geometry.LatLng
import org.maplibre.android.maps.MapLibreMap
import org.maplibre.android.maps.MapView
import org.maplibre.android.maps.Style
import org.maplibre.android.style.layers.Property
import org.maplibre.android.style.layers.PropertyFactory

class MainActivity : AppCompatActivity() {

    private lateinit var mapView: MapView
    private var mapLibreMap: MapLibreMap? = null

    private val ulbiLatLng = LatLng(-6.87332, 107.57597)

    private val mapStyleJson = """
        {
          "version": 8,
          "name": "ULBI Campus VMT",
          "sources": {
            "osm-basemap": {
              "type": "raster",
              "tiles": ["https://tile.openstreetmap.org/{z}/{x}/{y}.png"],
              "tileSize": 256,
              "attribution": "© OpenStreetMap contributors"
            },
            "ulbi-vmt": {
              "type": "raster",
              "tiles": ["https://zidanhairraramadhan.github.io/ulbi_rute_crootjs/vmt/tiles/{z}/{x}/{y}.png"],
              "tileSize": 256,
              "minzoom": 14,
              "maxzoom": 19,
              "bounds": [107.574767, -6.874731, 107.577172, -6.871916]
            }
          },
          "layers": [
            {
              "id": "osm-layer",
              "type": "raster",
              "source": "osm-basemap"
            },
            {
              "id": "ulbi-vmt-layer",
              "type": "raster",
              "source": "ulbi-vmt",
              "paint": {
                "raster-opacity": 0.92
              }
            }
          ]
        }
    """.trimIndent()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        MapLibre.getInstance(this)
        setContentView(R.layout.activity_main)

        mapView = findViewById(R.id.mapView)
        mapView.onCreate(savedInstanceState)

        val vmtSwitch = findViewById<SwitchMaterial>(R.id.vmtSwitch)
        val centerButton = findViewById<MaterialButton>(R.id.centerButton)

        mapView.getMapAsync { map ->
            mapLibreMap = map
            map.setStyle(Style.Builder().fromJson(mapStyleJson)) { style ->
                vmtSwitch.setOnCheckedChangeListener { _, isChecked ->
                    style.getLayer("ulbi-vmt-layer")?.setProperties(
                        PropertyFactory.visibility(if (isChecked) Property.VISIBLE else Property.NONE)
                    )
                }
            }
            map.cameraPosition = CameraPosition.Builder()
                .target(ulbiLatLng)
                .zoom(17.5)
                .build()
        }

        centerButton.setOnClickListener {
            mapLibreMap?.animateCamera(
                CameraUpdateFactory.newLatLngZoom(ulbiLatLng, 17.5),
                600
            )
        }
    }

    override fun onStart() {
        super.onStart()
        mapView.onStart()
    }

    override fun onResume() {
        super.onResume()
        mapView.onResume()
    }

    override fun onPause() {
        super.onPause()
        mapView.onPause()
    }

    override fun onStop() {
        super.onStop()
        mapView.onStop()
    }

    override fun onLowMemory() {
        super.onLowMemory()
        mapView.onLowMemory()
    }

    override fun onDestroy() {
        super.onDestroy()
        mapView.onDestroy()
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        mapView.onSaveInstanceState(outState)
    }
}
