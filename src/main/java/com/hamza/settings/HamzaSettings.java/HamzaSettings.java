package com.hamza.settings;
import org.bukkit.Bukkit;
import org.bukkit.Material;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.inventory.Inventory;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.plugin.java.JavaPlugin;
import java.util.Arrays;
public class HamzaSettings extends JavaPlugin {
public void onEnable(){ getLogger().info("HamzaSettings enabled - CHRA7 LIVE"); }
public boolean onCommand(CommandSender s, Command c, String l, String[] a){
if(!(s instanceof Player)){ s.sendMessage("Players only"); return true; }
Player p=(Player)s;
if(c.getName().equalsIgnoreCase("chra7")){ p.sendMessage("CHRA7 LIVE - Hamza Settings"); return true; }
Inventory inv=Bukkit.createInventory(null,27,"Hamza Settings");
inv.setItem(11, item(Material.GRASS_BLOCK,"World Settings"));
inv.setItem(13, item(Material.COMPASS,"Player Settings"));
inv.setItem(15, item(Material.BARRIER,"Close"));
p.openInventory(inv);
return true;
}
ItemStack item(Material m,String n){ ItemStack it=new ItemStack(m); ItemMeta meta=it.getItemMeta(); meta.setDisplayName(n); meta.setLore(Arrays.asList("Hamza Settings")); it.setItemMeta(meta); return it; }
  }
